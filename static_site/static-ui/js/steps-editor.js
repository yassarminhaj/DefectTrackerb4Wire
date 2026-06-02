import { Editor } from "https://esm.sh/@tiptap/core";
import StarterKit from "https://esm.sh/@tiptap/starter-kit";
import Image from "https://esm.sh/@tiptap/extension-image";
import { Placeholder } from "https://esm.sh/@tiptap/extensions";

const editorElement = document.querySelector("[data-steps-editor]");
const htmlOutput = document.querySelector("[data-steps-html]");

if (editorElement && htmlOutput && !window.defectStepsEditor) {
  const ResizableImage = Image.extend({
    addAttributes() {
      return {
        ...this.parent?.(),
        width: {
          default: null,
          parseHTML: (element) => element.getAttribute("width"),
          renderHTML: (attributes) => {
            if (!attributes.width) return {};
            return {
              width: attributes.width,
              style: `width: ${attributes.width}px; max-width: 100%;`,
            };
          },
        },
      };
    },

    addNodeView() {
      return ({ editor, node, getPos }) => {
        const wrapper = document.createElement("div");
        const image = document.createElement("img");
        const handle = document.createElement("span");

        wrapper.className = "resizable-image-node";
        wrapper.contentEditable = "false";
        image.src = node.attrs.src;
        image.alt = node.attrs.alt || "";
        image.title = node.attrs.title || "";
        image.draggable = false;
        handle.className = "image-resize-handle";
        handle.setAttribute("aria-hidden", "true");

        if (node.attrs.width) {
          image.style.width = `${node.attrs.width}px`;
        }

        wrapper.appendChild(image);
        wrapper.appendChild(handle);

        function setSelected(isSelected) {
          wrapper.classList.toggle("is-selected", isSelected);
        }

        image.addEventListener("click", () => {
          document.querySelectorAll(".resizable-image-node.is-selected").forEach((item) => {
            item.classList.remove("is-selected");
          });
          setSelected(true);
        });

        handle.addEventListener("mousedown", (event) => {
          event.preventDefault();
          event.stopPropagation();

          const startX = event.clientX;
          const startWidth = image.getBoundingClientRect().width;
          const editorWidth = editorElement.getBoundingClientRect().width - 32;

          function onMove(moveEvent) {
            const nextWidth = Math.max(120, Math.min(editorWidth, Math.round(startWidth + moveEvent.clientX - startX)));
            image.style.width = `${nextWidth}px`;
          }

          function onUp() {
            document.removeEventListener("mousemove", onMove);
            document.removeEventListener("mouseup", onUp);
            const nextWidth = Math.round(image.getBoundingClientRect().width);
            const position = getPos();

            if (typeof position === "number") {
              editor.view.dispatch(
                editor.view.state.tr.setNodeMarkup(position, undefined, {
                  ...node.attrs,
                  width: String(nextWidth),
                })
              );
              htmlOutput.value = editor.getHTML();
            }
          }

          document.addEventListener("mousemove", onMove);
          document.addEventListener("mouseup", onUp);
        });

        return {
          dom: wrapper,
          update(updatedNode) {
            if (updatedNode.type.name !== node.type.name) {
              return false;
            }
            node = updatedNode;
            image.src = updatedNode.attrs.src;
            image.alt = updatedNode.attrs.alt || "";
            image.title = updatedNode.attrs.title || "";
            image.style.width = updatedNode.attrs.width ? `${updatedNode.attrs.width}px` : "";
            return true;
          },
          selectNode() {
            setSelected(true);
          },
          deselectNode() {
            setSelected(false);
          },
        };
      };
    },
  });

  function getImageWidth() {
    const proseMirror = editorElement.querySelector(".ProseMirror");
    const editorWidth = (proseMirror || editorElement).getBoundingClientRect().width - 32;
    return String(Math.max(120, Math.min(520, Math.round(editorWidth || 420))));
  }

  function replaceTemporaryImageSource(editor, temporarySrc, finalSrc) {
    let imagePosition = null;

    editor.state.doc.descendants((node, position) => {
      if (node.type.name === "image" && node.attrs.src === temporarySrc) {
        imagePosition = position;
        return false;
      }
      return true;
    });

    if (typeof imagePosition !== "number") {
      return;
    }

    const imageNode = editor.state.doc.nodeAt(imagePosition);
    if (!imageNode) {
      return;
    }

    editor.view.dispatch(
      editor.state.tr.setNodeMarkup(imagePosition, undefined, {
        ...imageNode.attrs,
        src: finalSrc,
      })
    );
    htmlOutput.value = editor.getHTML();
  }

  const initialContent = editorElement.innerHTML.trim() || "<p></p>";

  const editor = new Editor({
    element: editorElement,
    extensions: [
      StarterKit,
      ResizableImage.configure({
        inline: false,
        allowBase64: true,
      }),
      Placeholder.configure({
        placeholder: "Enter steps to replicate...",
      }),
    ],
    content: initialContent,
    editorProps: {
      handlePaste(view, event) {
        const items = event.clipboardData && event.clipboardData.items
          ? Array.from(event.clipboardData.items)
          : [];
        const imageItems = items.filter((item) => item.type.indexOf("image/") === 0);

        if (!imageItems.length) {
          return false;
        }

        event.preventDefault();
        event.stopPropagation();

        const insertedImages = [];
        const imageContent = [];

        imageItems.forEach((item) => {
          const file = item.getAsFile();
          if (!file) return;
          const temporarySrc = URL.createObjectURL(file);
          const attrs = {
            src: temporarySrc,
            alt: "Pasted reproduction screenshot",
            width: getImageWidth(),
          };

          imageContent.push({ type: "image", attrs }, { type: "paragraph" });
          insertedImages.push({ file, temporarySrc });
        });

        if (!imageContent.length) {
          return true;
        }

        editor.commands.insertContent(imageContent);
        htmlOutput.value = editor.getHTML();

        insertedImages.forEach(({ file, temporarySrc }) => {
          const reader = new FileReader();
          reader.onload = () => {
            replaceTemporaryImageSource(editor, temporarySrc, reader.result);
            URL.revokeObjectURL(temporarySrc);
          };
          reader.onerror = () => {
            URL.revokeObjectURL(temporarySrc);
          };
          reader.readAsDataURL(file);
        });

        return true;
      },
    },
    onCreate({ editor }) {
      htmlOutput.value = editor.getHTML();
    },
    onUpdate({ editor }) {
      htmlOutput.value = editor.getHTML();
    },
  });

  window.defectStepsEditor = editor;

  const form = editorElement.closest("form");
  if (form) {
    form.addEventListener("submit", () => {
      htmlOutput.value = editor.getHTML();
    }, true);
  }
}

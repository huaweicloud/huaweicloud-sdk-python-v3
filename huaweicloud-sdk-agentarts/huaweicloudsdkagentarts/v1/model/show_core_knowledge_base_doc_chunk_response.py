# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreKnowledgeBaseDocChunkResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'title': 'str',
        'doc_id': 'str',
        'doc_name': 'str',
        'chunk_text': 'str',
        'created_at': 'str',
        'updated_at': 'str'
    }

    attribute_map = {
        'id': 'id',
        'title': 'title',
        'doc_id': 'doc_id',
        'doc_name': 'doc_name',
        'chunk_text': 'chunk_text',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, id=None, title=None, doc_id=None, doc_name=None, chunk_text=None, created_at=None, updated_at=None):
        r"""ShowCoreKnowledgeBaseDocChunkResponse

        The model defined in huaweicloud sdk

        :param id: 切片ID，唯一标识一个文档切片，最小长度：0，最大长度：64
        :type id: str
        :param title: 切片标题，最小长度：0，最大长度：65535
        :type title: str
        :param doc_id: 所属文档ID，最小长度：0，最大长度：64
        :type doc_id: str
        :param doc_name: 所属文档名称，最小长度：0，最大长度：256
        :type doc_name: str
        :param chunk_text: 切片内容，最小长度：0，最大长度：65535
        :type chunk_text: str
        :param created_at: 切片创建时间，ISO 8601格式。
        :type created_at: str
        :param updated_at: 切片最后更新时间，ISO 8601格式。
        :type updated_at: str
        """
        
        super().__init__()

        self._id = None
        self._title = None
        self._doc_id = None
        self._doc_name = None
        self._chunk_text = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if title is not None:
            self.title = title
        if doc_id is not None:
            self.doc_id = doc_id
        if doc_name is not None:
            self.doc_name = doc_name
        if chunk_text is not None:
            self.chunk_text = chunk_text
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def id(self):
        r"""Gets the id of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片ID，唯一标识一个文档切片，最小长度：0，最大长度：64

        :return: The id of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片ID，唯一标识一个文档切片，最小长度：0，最大长度：64

        :param id: The id of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type id: str
        """
        self._id = id

    @property
    def title(self):
        r"""Gets the title of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片标题，最小长度：0，最大长度：65535

        :return: The title of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._title

    @title.setter
    def title(self, title):
        r"""Sets the title of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片标题，最小长度：0，最大长度：65535

        :param title: The title of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type title: str
        """
        self._title = title

    @property
    def doc_id(self):
        r"""Gets the doc_id of this ShowCoreKnowledgeBaseDocChunkResponse.

        所属文档ID，最小长度：0，最大长度：64

        :return: The doc_id of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._doc_id

    @doc_id.setter
    def doc_id(self, doc_id):
        r"""Sets the doc_id of this ShowCoreKnowledgeBaseDocChunkResponse.

        所属文档ID，最小长度：0，最大长度：64

        :param doc_id: The doc_id of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type doc_id: str
        """
        self._doc_id = doc_id

    @property
    def doc_name(self):
        r"""Gets the doc_name of this ShowCoreKnowledgeBaseDocChunkResponse.

        所属文档名称，最小长度：0，最大长度：256

        :return: The doc_name of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._doc_name

    @doc_name.setter
    def doc_name(self, doc_name):
        r"""Sets the doc_name of this ShowCoreKnowledgeBaseDocChunkResponse.

        所属文档名称，最小长度：0，最大长度：256

        :param doc_name: The doc_name of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type doc_name: str
        """
        self._doc_name = doc_name

    @property
    def chunk_text(self):
        r"""Gets the chunk_text of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片内容，最小长度：0，最大长度：65535

        :return: The chunk_text of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._chunk_text

    @chunk_text.setter
    def chunk_text(self, chunk_text):
        r"""Sets the chunk_text of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片内容，最小长度：0，最大长度：65535

        :param chunk_text: The chunk_text of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type chunk_text: str
        """
        self._chunk_text = chunk_text

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片创建时间，ISO 8601格式。

        :return: The created_at of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片创建时间，ISO 8601格式。

        :param created_at: The created_at of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type created_at: str
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片最后更新时间，ISO 8601格式。

        :return: The updated_at of this ShowCoreKnowledgeBaseDocChunkResponse.
        :rtype: str
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowCoreKnowledgeBaseDocChunkResponse.

        切片最后更新时间，ISO 8601格式。

        :param updated_at: The updated_at of this ShowCoreKnowledgeBaseDocChunkResponse.
        :type updated_at: str
        """
        self._updated_at = updated_at

    def to_dict(self):
        import warnings
        warnings.warn("ShowCoreKnowledgeBaseDocChunkResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ShowCoreKnowledgeBaseDocChunkResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCoreKnowledgeBaseDocsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'knowledge_base_id': 'str',
        'id': 'str',
        'name': 'str',
        'doc_type': 'str',
        'status': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'knowledge_base_id': 'knowledge_base_id',
        'id': 'id',
        'name': 'name',
        'doc_type': 'doc_type',
        'status': 'status',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, knowledge_base_id=None, id=None, name=None, doc_type=None, status=None, offset=None, limit=None):
        r"""ListCoreKnowledgeBaseDocsRequest

        The model defined in huaweicloud sdk

        :param knowledge_base_id: 知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64
        :type knowledge_base_id: str
        :param id: 文档ID，唯一标识一个文档，最小长度：0，最大长度：64
        :type id: str
        :param name: 文档名称，支持模糊查询，最小长度：0，最大长度：1024
        :type name: str
        :param doc_type: 文档格式。枚举：txt/md/html/csv/doc/docx/xls/xlsx/pdf/ppt/pptx/jpg/jpeg/png
        :type doc_type: str
        :param status: 状态。（COMPLETED：处理完成；FAILED：处理失败；QUEUED：排队中；DELETING：删除中；PROCESSING：处理中；UPDATE_FAILED：更新失败）
        :type status: str
        :param offset: 偏移量，最小值：0，最大值：10000，默认值：0
        :type offset: int
        :param limit: 最大返回数量，最小值：1，最大值：1000，默认值：10
        :type limit: int
        """
        
        

        self._knowledge_base_id = None
        self._id = None
        self._name = None
        self._doc_type = None
        self._status = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        self.knowledge_base_id = knowledge_base_id
        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if doc_type is not None:
            self.doc_type = doc_type
        if status is not None:
            self.status = status
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def knowledge_base_id(self):
        r"""Gets the knowledge_base_id of this ListCoreKnowledgeBaseDocsRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :return: The knowledge_base_id of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: str
        """
        return self._knowledge_base_id

    @knowledge_base_id.setter
    def knowledge_base_id(self, knowledge_base_id):
        r"""Sets the knowledge_base_id of this ListCoreKnowledgeBaseDocsRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :param knowledge_base_id: The knowledge_base_id of this ListCoreKnowledgeBaseDocsRequest.
        :type knowledge_base_id: str
        """
        self._knowledge_base_id = knowledge_base_id

    @property
    def id(self):
        r"""Gets the id of this ListCoreKnowledgeBaseDocsRequest.

        文档ID，唯一标识一个文档，最小长度：0，最大长度：64

        :return: The id of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ListCoreKnowledgeBaseDocsRequest.

        文档ID，唯一标识一个文档，最小长度：0，最大长度：64

        :param id: The id of this ListCoreKnowledgeBaseDocsRequest.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ListCoreKnowledgeBaseDocsRequest.

        文档名称，支持模糊查询，最小长度：0，最大长度：1024

        :return: The name of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListCoreKnowledgeBaseDocsRequest.

        文档名称，支持模糊查询，最小长度：0，最大长度：1024

        :param name: The name of this ListCoreKnowledgeBaseDocsRequest.
        :type name: str
        """
        self._name = name

    @property
    def doc_type(self):
        r"""Gets the doc_type of this ListCoreKnowledgeBaseDocsRequest.

        文档格式。枚举：txt/md/html/csv/doc/docx/xls/xlsx/pdf/ppt/pptx/jpg/jpeg/png

        :return: The doc_type of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: str
        """
        return self._doc_type

    @doc_type.setter
    def doc_type(self, doc_type):
        r"""Sets the doc_type of this ListCoreKnowledgeBaseDocsRequest.

        文档格式。枚举：txt/md/html/csv/doc/docx/xls/xlsx/pdf/ppt/pptx/jpg/jpeg/png

        :param doc_type: The doc_type of this ListCoreKnowledgeBaseDocsRequest.
        :type doc_type: str
        """
        self._doc_type = doc_type

    @property
    def status(self):
        r"""Gets the status of this ListCoreKnowledgeBaseDocsRequest.

        状态。（COMPLETED：处理完成；FAILED：处理失败；QUEUED：排队中；DELETING：删除中；PROCESSING：处理中；UPDATE_FAILED：更新失败）

        :return: The status of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListCoreKnowledgeBaseDocsRequest.

        状态。（COMPLETED：处理完成；FAILED：处理失败；QUEUED：排队中；DELETING：删除中；PROCESSING：处理中；UPDATE_FAILED：更新失败）

        :param status: The status of this ListCoreKnowledgeBaseDocsRequest.
        :type status: str
        """
        self._status = status

    @property
    def offset(self):
        r"""Gets the offset of this ListCoreKnowledgeBaseDocsRequest.

        偏移量，最小值：0，最大值：10000，默认值：0

        :return: The offset of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCoreKnowledgeBaseDocsRequest.

        偏移量，最小值：0，最大值：10000，默认值：0

        :param offset: The offset of this ListCoreKnowledgeBaseDocsRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListCoreKnowledgeBaseDocsRequest.

        最大返回数量，最小值：1，最大值：1000，默认值：10

        :return: The limit of this ListCoreKnowledgeBaseDocsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCoreKnowledgeBaseDocsRequest.

        最大返回数量，最小值：1，最大值：1000，默认值：10

        :param limit: The limit of this ListCoreKnowledgeBaseDocsRequest.
        :type limit: int
        """
        self._limit = limit

    def to_dict(self):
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
        if not isinstance(other, ListCoreKnowledgeBaseDocsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

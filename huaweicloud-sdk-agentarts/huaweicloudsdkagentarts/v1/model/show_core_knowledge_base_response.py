# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreKnowledgeBaseResponse(SdkResponse):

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
        'name': 'str',
        'description': 'str',
        'status': 'str',
        'failure_reason': 'str',
        'doc_count': 'int',
        'storage_size': 'int',
        'model_conf': 'CoreKnowledgeBaseModelConf',
        'parse_conf': 'CoreKnowledgeBaseParseConf',
        'data_sources': 'list[CoreKnowledgeBaseDataSource]',
        'created_at': 'str',
        'updated_at': 'str',
        'public_access': 'object'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'description': 'description',
        'status': 'status',
        'failure_reason': 'failure_reason',
        'doc_count': 'doc_count',
        'storage_size': 'storage_size',
        'model_conf': 'model_conf',
        'parse_conf': 'parse_conf',
        'data_sources': 'data_sources',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'public_access': 'public_access'
    }

    def __init__(self, id=None, name=None, description=None, status=None, failure_reason=None, doc_count=None, storage_size=None, model_conf=None, parse_conf=None, data_sources=None, created_at=None, updated_at=None, public_access=None):
        r"""ShowCoreKnowledgeBaseResponse

        The model defined in huaweicloud sdk

        :param id: 知识库ID，最小长度：1，最大长度：64
        :type id: str
        :param name: 知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$
        :type name: str
        :param description: 知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000
        :type description: str
        :param status: 知识库状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）
        :type status: str
        :param failure_reason: 知识库创建失败的原因，已按请求语言（Accept-Language）本地化。
        :type failure_reason: str
        :param doc_count: 知识库中文档的数量，最小值：0，最大值：100000
        :type doc_count: int
        :param storage_size: 知识库存储容量，单位为字节（Byte），最小值：0，最大值：102400000000
        :type storage_size: int
        :param model_conf: 模型配置，包含向量模型和精排模型。
        :type model_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelConf`
        :param parse_conf: 切片配置，定义文档切分为知识片段的方式。
        :type parse_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseParseConf`
        :param data_sources: 数据源列表，知识库的文档来源配置，数组长度：0 - 100
        :type data_sources: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseDataSource`]
        :param created_at: 知识库创建时间，ISO 8601格式。
        :type created_at: str
        :param updated_at: 知识库最后更新时间，ISO 8601格式。
        :type updated_at: str
        :param public_access: 知识库的公网访问地址，默认由部署配置提供，可用环境变量覆盖。
        :type public_access: object
        """
        
        super().__init__()

        self._id = None
        self._name = None
        self._description = None
        self._status = None
        self._failure_reason = None
        self._doc_count = None
        self._storage_size = None
        self._model_conf = None
        self._parse_conf = None
        self._data_sources = None
        self._created_at = None
        self._updated_at = None
        self._public_access = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if status is not None:
            self.status = status
        if failure_reason is not None:
            self.failure_reason = failure_reason
        if doc_count is not None:
            self.doc_count = doc_count
        if storage_size is not None:
            self.storage_size = storage_size
        if model_conf is not None:
            self.model_conf = model_conf
        if parse_conf is not None:
            self.parse_conf = parse_conf
        if data_sources is not None:
            self.data_sources = data_sources
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if public_access is not None:
            self.public_access = public_access

    @property
    def id(self):
        r"""Gets the id of this ShowCoreKnowledgeBaseResponse.

        知识库ID，最小长度：1，最大长度：64

        :return: The id of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowCoreKnowledgeBaseResponse.

        知识库ID，最小长度：1，最大长度：64

        :param id: The id of this ShowCoreKnowledgeBaseResponse.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ShowCoreKnowledgeBaseResponse.

        知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$

        :return: The name of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowCoreKnowledgeBaseResponse.

        知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$

        :param name: The name of this ShowCoreKnowledgeBaseResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this ShowCoreKnowledgeBaseResponse.

        知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000

        :return: The description of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ShowCoreKnowledgeBaseResponse.

        知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000

        :param description: The description of this ShowCoreKnowledgeBaseResponse.
        :type description: str
        """
        self._description = description

    @property
    def status(self):
        r"""Gets the status of this ShowCoreKnowledgeBaseResponse.

        知识库状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）

        :return: The status of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowCoreKnowledgeBaseResponse.

        知识库状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）

        :param status: The status of this ShowCoreKnowledgeBaseResponse.
        :type status: str
        """
        self._status = status

    @property
    def failure_reason(self):
        r"""Gets the failure_reason of this ShowCoreKnowledgeBaseResponse.

        知识库创建失败的原因，已按请求语言（Accept-Language）本地化。

        :return: The failure_reason of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._failure_reason

    @failure_reason.setter
    def failure_reason(self, failure_reason):
        r"""Sets the failure_reason of this ShowCoreKnowledgeBaseResponse.

        知识库创建失败的原因，已按请求语言（Accept-Language）本地化。

        :param failure_reason: The failure_reason of this ShowCoreKnowledgeBaseResponse.
        :type failure_reason: str
        """
        self._failure_reason = failure_reason

    @property
    def doc_count(self):
        r"""Gets the doc_count of this ShowCoreKnowledgeBaseResponse.

        知识库中文档的数量，最小值：0，最大值：100000

        :return: The doc_count of this ShowCoreKnowledgeBaseResponse.
        :rtype: int
        """
        return self._doc_count

    @doc_count.setter
    def doc_count(self, doc_count):
        r"""Sets the doc_count of this ShowCoreKnowledgeBaseResponse.

        知识库中文档的数量，最小值：0，最大值：100000

        :param doc_count: The doc_count of this ShowCoreKnowledgeBaseResponse.
        :type doc_count: int
        """
        self._doc_count = doc_count

    @property
    def storage_size(self):
        r"""Gets the storage_size of this ShowCoreKnowledgeBaseResponse.

        知识库存储容量，单位为字节（Byte），最小值：0，最大值：102400000000

        :return: The storage_size of this ShowCoreKnowledgeBaseResponse.
        :rtype: int
        """
        return self._storage_size

    @storage_size.setter
    def storage_size(self, storage_size):
        r"""Sets the storage_size of this ShowCoreKnowledgeBaseResponse.

        知识库存储容量，单位为字节（Byte），最小值：0，最大值：102400000000

        :param storage_size: The storage_size of this ShowCoreKnowledgeBaseResponse.
        :type storage_size: int
        """
        self._storage_size = storage_size

    @property
    def model_conf(self):
        r"""Gets the model_conf of this ShowCoreKnowledgeBaseResponse.

        模型配置，包含向量模型和精排模型。

        :return: The model_conf of this ShowCoreKnowledgeBaseResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelConf`
        """
        return self._model_conf

    @model_conf.setter
    def model_conf(self, model_conf):
        r"""Sets the model_conf of this ShowCoreKnowledgeBaseResponse.

        模型配置，包含向量模型和精排模型。

        :param model_conf: The model_conf of this ShowCoreKnowledgeBaseResponse.
        :type model_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelConf`
        """
        self._model_conf = model_conf

    @property
    def parse_conf(self):
        r"""Gets the parse_conf of this ShowCoreKnowledgeBaseResponse.

        切片配置，定义文档切分为知识片段的方式。

        :return: The parse_conf of this ShowCoreKnowledgeBaseResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseParseConf`
        """
        return self._parse_conf

    @parse_conf.setter
    def parse_conf(self, parse_conf):
        r"""Sets the parse_conf of this ShowCoreKnowledgeBaseResponse.

        切片配置，定义文档切分为知识片段的方式。

        :param parse_conf: The parse_conf of this ShowCoreKnowledgeBaseResponse.
        :type parse_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseParseConf`
        """
        self._parse_conf = parse_conf

    @property
    def data_sources(self):
        r"""Gets the data_sources of this ShowCoreKnowledgeBaseResponse.

        数据源列表，知识库的文档来源配置，数组长度：0 - 100

        :return: The data_sources of this ShowCoreKnowledgeBaseResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseDataSource`]
        """
        return self._data_sources

    @data_sources.setter
    def data_sources(self, data_sources):
        r"""Sets the data_sources of this ShowCoreKnowledgeBaseResponse.

        数据源列表，知识库的文档来源配置，数组长度：0 - 100

        :param data_sources: The data_sources of this ShowCoreKnowledgeBaseResponse.
        :type data_sources: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseDataSource`]
        """
        self._data_sources = data_sources

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowCoreKnowledgeBaseResponse.

        知识库创建时间，ISO 8601格式。

        :return: The created_at of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowCoreKnowledgeBaseResponse.

        知识库创建时间，ISO 8601格式。

        :param created_at: The created_at of this ShowCoreKnowledgeBaseResponse.
        :type created_at: str
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowCoreKnowledgeBaseResponse.

        知识库最后更新时间，ISO 8601格式。

        :return: The updated_at of this ShowCoreKnowledgeBaseResponse.
        :rtype: str
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowCoreKnowledgeBaseResponse.

        知识库最后更新时间，ISO 8601格式。

        :param updated_at: The updated_at of this ShowCoreKnowledgeBaseResponse.
        :type updated_at: str
        """
        self._updated_at = updated_at

    @property
    def public_access(self):
        r"""Gets the public_access of this ShowCoreKnowledgeBaseResponse.

        知识库的公网访问地址，默认由部署配置提供，可用环境变量覆盖。

        :return: The public_access of this ShowCoreKnowledgeBaseResponse.
        :rtype: object
        """
        return self._public_access

    @public_access.setter
    def public_access(self, public_access):
        r"""Sets the public_access of this ShowCoreKnowledgeBaseResponse.

        知识库的公网访问地址，默认由部署配置提供，可用环境变量覆盖。

        :param public_access: The public_access of this ShowCoreKnowledgeBaseResponse.
        :type public_access: object
        """
        self._public_access = public_access

    def to_dict(self):
        import warnings
        warnings.warn("ShowCoreKnowledgeBaseResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowCoreKnowledgeBaseResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

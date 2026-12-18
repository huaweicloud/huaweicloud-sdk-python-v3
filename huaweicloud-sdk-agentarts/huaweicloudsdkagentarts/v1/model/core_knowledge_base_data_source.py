# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseDataSource:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'obs_path': 'str',
        'agency_name': 'str',
        'auto_sync': 'bool'
    }

    attribute_map = {
        'type': 'type',
        'obs_path': 'obs_path',
        'agency_name': 'agency_name',
        'auto_sync': 'auto_sync'
    }

    def __init__(self, type=None, obs_path=None, agency_name=None, auto_sync=None):
        r"""CoreKnowledgeBaseDataSource

        The model defined in huaweicloud sdk

        :param type: 数据源类型，当前仅支持OBS（对象存储服务）。（OBS：华为云对象存储服务）
        :type type: str
        :param obs_path: OBS数据源路径，格式为"桶名/对象前缀"，知识库将从该路径读取文档，最小长度：1，最大长度：1024
        :type obs_path: str
        :param agency_name: 委托名称，用于访问OBS的IAM委托，最小长度：1，最大长度：64
        :type agency_name: str
        :param auto_sync: 是否自动同步，开启后当OBS路径下文件变更时自动同步到知识库。默认false。
        :type auto_sync: bool
        """
        
        

        self._type = None
        self._obs_path = None
        self._agency_name = None
        self._auto_sync = None
        self.discriminator = None

        self.type = type
        if obs_path is not None:
            self.obs_path = obs_path
        if agency_name is not None:
            self.agency_name = agency_name
        if auto_sync is not None:
            self.auto_sync = auto_sync

    @property
    def type(self):
        r"""Gets the type of this CoreKnowledgeBaseDataSource.

        数据源类型，当前仅支持OBS（对象存储服务）。（OBS：华为云对象存储服务）

        :return: The type of this CoreKnowledgeBaseDataSource.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this CoreKnowledgeBaseDataSource.

        数据源类型，当前仅支持OBS（对象存储服务）。（OBS：华为云对象存储服务）

        :param type: The type of this CoreKnowledgeBaseDataSource.
        :type type: str
        """
        self._type = type

    @property
    def obs_path(self):
        r"""Gets the obs_path of this CoreKnowledgeBaseDataSource.

        OBS数据源路径，格式为"桶名/对象前缀"，知识库将从该路径读取文档，最小长度：1，最大长度：1024

        :return: The obs_path of this CoreKnowledgeBaseDataSource.
        :rtype: str
        """
        return self._obs_path

    @obs_path.setter
    def obs_path(self, obs_path):
        r"""Sets the obs_path of this CoreKnowledgeBaseDataSource.

        OBS数据源路径，格式为"桶名/对象前缀"，知识库将从该路径读取文档，最小长度：1，最大长度：1024

        :param obs_path: The obs_path of this CoreKnowledgeBaseDataSource.
        :type obs_path: str
        """
        self._obs_path = obs_path

    @property
    def agency_name(self):
        r"""Gets the agency_name of this CoreKnowledgeBaseDataSource.

        委托名称，用于访问OBS的IAM委托，最小长度：1，最大长度：64

        :return: The agency_name of this CoreKnowledgeBaseDataSource.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this CoreKnowledgeBaseDataSource.

        委托名称，用于访问OBS的IAM委托，最小长度：1，最大长度：64

        :param agency_name: The agency_name of this CoreKnowledgeBaseDataSource.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def auto_sync(self):
        r"""Gets the auto_sync of this CoreKnowledgeBaseDataSource.

        是否自动同步，开启后当OBS路径下文件变更时自动同步到知识库。默认false。

        :return: The auto_sync of this CoreKnowledgeBaseDataSource.
        :rtype: bool
        """
        return self._auto_sync

    @auto_sync.setter
    def auto_sync(self, auto_sync):
        r"""Sets the auto_sync of this CoreKnowledgeBaseDataSource.

        是否自动同步，开启后当OBS路径下文件变更时自动同步到知识库。默认false。

        :param auto_sync: The auto_sync of this CoreKnowledgeBaseDataSource.
        :type auto_sync: bool
        """
        self._auto_sync = auto_sync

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
        if not isinstance(other, CoreKnowledgeBaseDataSource):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

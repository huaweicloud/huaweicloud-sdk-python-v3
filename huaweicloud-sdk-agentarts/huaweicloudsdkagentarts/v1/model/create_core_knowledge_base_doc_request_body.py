# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreKnowledgeBaseDocRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'add_type': 'str',
        'doc_paths': 'list[str]',
        'obs_address': 'str',
        'agency_name': 'str',
        'doc_name': 'str'
    }

    attribute_map = {
        'add_type': 'add_type',
        'doc_paths': 'doc_paths',
        'obs_address': 'obs_address',
        'agency_name': 'agency_name',
        'doc_name': 'doc_name'
    }

    def __init__(self, add_type=None, doc_paths=None, obs_address=None, agency_name=None, doc_name=None):
        r"""CreateCoreKnowledgeBaseDocRequestBody

        The model defined in huaweicloud sdk

        :param add_type: 文档导入方式，LOCAL-本地上传（需先调用获取上传地址接口拿到obs_path），OBS-OBS导入。（LOCAL：本地上传；OBS：OBS导入）
        :type add_type: str
        :param doc_paths: 文件路径列表，当import_type为LOCAL时必填，使用"获取知识库文档本地上传地址"接口返回的obs_path。OBS 导入时该字段不参与导入，可不传或传空数组，数组长度：0 - 100
        :type doc_paths: list[str]
        :param obs_address: OBS地址，当import_type为OBS时必填，格式为"obs://桶名/对象前缀"，最小长度：1，最大长度：1024
        :type obs_address: str
        :param agency_name: 委托名称，OBS 导入时用于换取临时凭据读取用户桶，取 IAM 委托列表里的委托名称（不是 URN），最小长度：1，最大长度：64
        :type agency_name: str
        :param doc_name: 本地导入的文档展示名，仅当 doc_paths 只有一篇时生效，最小长度：0，最大长度：256
        :type doc_name: str
        """
        
        

        self._add_type = None
        self._doc_paths = None
        self._obs_address = None
        self._agency_name = None
        self._doc_name = None
        self.discriminator = None

        self.add_type = add_type
        if doc_paths is not None:
            self.doc_paths = doc_paths
        if obs_address is not None:
            self.obs_address = obs_address
        if agency_name is not None:
            self.agency_name = agency_name
        if doc_name is not None:
            self.doc_name = doc_name

    @property
    def add_type(self):
        r"""Gets the add_type of this CreateCoreKnowledgeBaseDocRequestBody.

        文档导入方式，LOCAL-本地上传（需先调用获取上传地址接口拿到obs_path），OBS-OBS导入。（LOCAL：本地上传；OBS：OBS导入）

        :return: The add_type of this CreateCoreKnowledgeBaseDocRequestBody.
        :rtype: str
        """
        return self._add_type

    @add_type.setter
    def add_type(self, add_type):
        r"""Sets the add_type of this CreateCoreKnowledgeBaseDocRequestBody.

        文档导入方式，LOCAL-本地上传（需先调用获取上传地址接口拿到obs_path），OBS-OBS导入。（LOCAL：本地上传；OBS：OBS导入）

        :param add_type: The add_type of this CreateCoreKnowledgeBaseDocRequestBody.
        :type add_type: str
        """
        self._add_type = add_type

    @property
    def doc_paths(self):
        r"""Gets the doc_paths of this CreateCoreKnowledgeBaseDocRequestBody.

        文件路径列表，当import_type为LOCAL时必填，使用"获取知识库文档本地上传地址"接口返回的obs_path。OBS 导入时该字段不参与导入，可不传或传空数组，数组长度：0 - 100

        :return: The doc_paths of this CreateCoreKnowledgeBaseDocRequestBody.
        :rtype: list[str]
        """
        return self._doc_paths

    @doc_paths.setter
    def doc_paths(self, doc_paths):
        r"""Sets the doc_paths of this CreateCoreKnowledgeBaseDocRequestBody.

        文件路径列表，当import_type为LOCAL时必填，使用"获取知识库文档本地上传地址"接口返回的obs_path。OBS 导入时该字段不参与导入，可不传或传空数组，数组长度：0 - 100

        :param doc_paths: The doc_paths of this CreateCoreKnowledgeBaseDocRequestBody.
        :type doc_paths: list[str]
        """
        self._doc_paths = doc_paths

    @property
    def obs_address(self):
        r"""Gets the obs_address of this CreateCoreKnowledgeBaseDocRequestBody.

        OBS地址，当import_type为OBS时必填，格式为"obs://桶名/对象前缀"，最小长度：1，最大长度：1024

        :return: The obs_address of this CreateCoreKnowledgeBaseDocRequestBody.
        :rtype: str
        """
        return self._obs_address

    @obs_address.setter
    def obs_address(self, obs_address):
        r"""Sets the obs_address of this CreateCoreKnowledgeBaseDocRequestBody.

        OBS地址，当import_type为OBS时必填，格式为"obs://桶名/对象前缀"，最小长度：1，最大长度：1024

        :param obs_address: The obs_address of this CreateCoreKnowledgeBaseDocRequestBody.
        :type obs_address: str
        """
        self._obs_address = obs_address

    @property
    def agency_name(self):
        r"""Gets the agency_name of this CreateCoreKnowledgeBaseDocRequestBody.

        委托名称，OBS 导入时用于换取临时凭据读取用户桶，取 IAM 委托列表里的委托名称（不是 URN），最小长度：1，最大长度：64

        :return: The agency_name of this CreateCoreKnowledgeBaseDocRequestBody.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this CreateCoreKnowledgeBaseDocRequestBody.

        委托名称，OBS 导入时用于换取临时凭据读取用户桶，取 IAM 委托列表里的委托名称（不是 URN），最小长度：1，最大长度：64

        :param agency_name: The agency_name of this CreateCoreKnowledgeBaseDocRequestBody.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def doc_name(self):
        r"""Gets the doc_name of this CreateCoreKnowledgeBaseDocRequestBody.

        本地导入的文档展示名，仅当 doc_paths 只有一篇时生效，最小长度：0，最大长度：256

        :return: The doc_name of this CreateCoreKnowledgeBaseDocRequestBody.
        :rtype: str
        """
        return self._doc_name

    @doc_name.setter
    def doc_name(self, doc_name):
        r"""Sets the doc_name of this CreateCoreKnowledgeBaseDocRequestBody.

        本地导入的文档展示名，仅当 doc_paths 只有一篇时生效，最小长度：0，最大长度：256

        :param doc_name: The doc_name of this CreateCoreKnowledgeBaseDocRequestBody.
        :type doc_name: str
        """
        self._doc_name = doc_name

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
        if not isinstance(other, CreateCoreKnowledgeBaseDocRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

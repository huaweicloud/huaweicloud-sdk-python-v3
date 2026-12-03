# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreBrowserProfileResponse(SdkResponse):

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
        'last_saved_browser_id': 'str',
        'last_saved_browser_name': 'str',
        'last_saved_browser_session_id': 'str',
        'last_saved_browser_session_name': 'str',
        'last_saved_at': 'datetime',
        'tags': 'list[CoreToolsTag]',
        'created_at': 'datetime'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'description': 'description',
        'last_saved_browser_id': 'last_saved_browser_id',
        'last_saved_browser_name': 'last_saved_browser_name',
        'last_saved_browser_session_id': 'last_saved_browser_session_id',
        'last_saved_browser_session_name': 'last_saved_browser_session_name',
        'last_saved_at': 'last_saved_at',
        'tags': 'tags',
        'created_at': 'created_at'
    }

    def __init__(self, id=None, name=None, description=None, last_saved_browser_id=None, last_saved_browser_name=None, last_saved_browser_session_id=None, last_saved_browser_session_name=None, last_saved_at=None, tags=None, created_at=None):
        r"""CreateCoreBrowserProfileResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释：** 浏览器配置ID。 **取值范围：** 符合UUID规则^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$的36位字符串。
        :type id: str
        :param name: **参数解释：** 浏览器配置的名称。 **取值范围：** 符合正则^[a-z][a-z0-9-]{0,38}[a-z0-9]$，即必须以小写字母开头，小写字母或数字结尾，中间可包含数字、小写字母、中划线，字符长度必须在2-40个字符之间。
        :type name: str
        :param description: **参数解释：** 浏览器配置的描述。 **取值范围：** 任意字符，长度不能超过4096个字符
        :type description: str
        :param last_saved_browser_id: **参数解释：** 最近保存的浏览器ID。 **取值范围：** 长度36到36个字符。
        :type last_saved_browser_id: str
        :param last_saved_browser_name: **参数解释：** 最近保存的浏览器名称。 **取值范围：** 长度1到64个字符。
        :type last_saved_browser_name: str
        :param last_saved_browser_session_id: **参数解释：** 最近保存的浏览器会话ID。 **取值范围：** 长度36到36个字符。
        :type last_saved_browser_session_id: str
        :param last_saved_browser_session_name: **参数解释：** 最近保存的浏览器会话名称。 **取值范围：** 长度1到128个字符。
        :type last_saved_browser_session_name: str
        :param last_saved_at: **参数解释：** 最近保存时间。 **取值范围：** ISO 8601日期时间格式字符串。
        :type last_saved_at: datetime
        :param tags: **参数解释：** 资源标签。 **取值范围：** 数组长度0到20个元素。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreToolsTag`]
        :param created_at: **参数解释：** 创建时间。 **取值范围：** ISO 8601日期时间格式字符串。
        :type created_at: datetime
        """
        
        super().__init__()

        self._id = None
        self._name = None
        self._description = None
        self._last_saved_browser_id = None
        self._last_saved_browser_name = None
        self._last_saved_browser_session_id = None
        self._last_saved_browser_session_name = None
        self._last_saved_at = None
        self._tags = None
        self._created_at = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if last_saved_browser_id is not None:
            self.last_saved_browser_id = last_saved_browser_id
        if last_saved_browser_name is not None:
            self.last_saved_browser_name = last_saved_browser_name
        if last_saved_browser_session_id is not None:
            self.last_saved_browser_session_id = last_saved_browser_session_id
        if last_saved_browser_session_name is not None:
            self.last_saved_browser_session_name = last_saved_browser_session_name
        if last_saved_at is not None:
            self.last_saved_at = last_saved_at
        if tags is not None:
            self.tags = tags
        if created_at is not None:
            self.created_at = created_at

    @property
    def id(self):
        r"""Gets the id of this CreateCoreBrowserProfileResponse.

        **参数解释：** 浏览器配置ID。 **取值范围：** 符合UUID规则^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$的36位字符串。

        :return: The id of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this CreateCoreBrowserProfileResponse.

        **参数解释：** 浏览器配置ID。 **取值范围：** 符合UUID规则^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$的36位字符串。

        :param id: The id of this CreateCoreBrowserProfileResponse.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this CreateCoreBrowserProfileResponse.

        **参数解释：** 浏览器配置的名称。 **取值范围：** 符合正则^[a-z][a-z0-9-]{0,38}[a-z0-9]$，即必须以小写字母开头，小写字母或数字结尾，中间可包含数字、小写字母、中划线，字符长度必须在2-40个字符之间。

        :return: The name of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateCoreBrowserProfileResponse.

        **参数解释：** 浏览器配置的名称。 **取值范围：** 符合正则^[a-z][a-z0-9-]{0,38}[a-z0-9]$，即必须以小写字母开头，小写字母或数字结尾，中间可包含数字、小写字母、中划线，字符长度必须在2-40个字符之间。

        :param name: The name of this CreateCoreBrowserProfileResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateCoreBrowserProfileResponse.

        **参数解释：** 浏览器配置的描述。 **取值范围：** 任意字符，长度不能超过4096个字符

        :return: The description of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateCoreBrowserProfileResponse.

        **参数解释：** 浏览器配置的描述。 **取值范围：** 任意字符，长度不能超过4096个字符

        :param description: The description of this CreateCoreBrowserProfileResponse.
        :type description: str
        """
        self._description = description

    @property
    def last_saved_browser_id(self):
        r"""Gets the last_saved_browser_id of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器ID。 **取值范围：** 长度36到36个字符。

        :return: The last_saved_browser_id of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._last_saved_browser_id

    @last_saved_browser_id.setter
    def last_saved_browser_id(self, last_saved_browser_id):
        r"""Sets the last_saved_browser_id of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器ID。 **取值范围：** 长度36到36个字符。

        :param last_saved_browser_id: The last_saved_browser_id of this CreateCoreBrowserProfileResponse.
        :type last_saved_browser_id: str
        """
        self._last_saved_browser_id = last_saved_browser_id

    @property
    def last_saved_browser_name(self):
        r"""Gets the last_saved_browser_name of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器名称。 **取值范围：** 长度1到64个字符。

        :return: The last_saved_browser_name of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._last_saved_browser_name

    @last_saved_browser_name.setter
    def last_saved_browser_name(self, last_saved_browser_name):
        r"""Sets the last_saved_browser_name of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器名称。 **取值范围：** 长度1到64个字符。

        :param last_saved_browser_name: The last_saved_browser_name of this CreateCoreBrowserProfileResponse.
        :type last_saved_browser_name: str
        """
        self._last_saved_browser_name = last_saved_browser_name

    @property
    def last_saved_browser_session_id(self):
        r"""Gets the last_saved_browser_session_id of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器会话ID。 **取值范围：** 长度36到36个字符。

        :return: The last_saved_browser_session_id of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._last_saved_browser_session_id

    @last_saved_browser_session_id.setter
    def last_saved_browser_session_id(self, last_saved_browser_session_id):
        r"""Sets the last_saved_browser_session_id of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器会话ID。 **取值范围：** 长度36到36个字符。

        :param last_saved_browser_session_id: The last_saved_browser_session_id of this CreateCoreBrowserProfileResponse.
        :type last_saved_browser_session_id: str
        """
        self._last_saved_browser_session_id = last_saved_browser_session_id

    @property
    def last_saved_browser_session_name(self):
        r"""Gets the last_saved_browser_session_name of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器会话名称。 **取值范围：** 长度1到128个字符。

        :return: The last_saved_browser_session_name of this CreateCoreBrowserProfileResponse.
        :rtype: str
        """
        return self._last_saved_browser_session_name

    @last_saved_browser_session_name.setter
    def last_saved_browser_session_name(self, last_saved_browser_session_name):
        r"""Sets the last_saved_browser_session_name of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存的浏览器会话名称。 **取值范围：** 长度1到128个字符。

        :param last_saved_browser_session_name: The last_saved_browser_session_name of this CreateCoreBrowserProfileResponse.
        :type last_saved_browser_session_name: str
        """
        self._last_saved_browser_session_name = last_saved_browser_session_name

    @property
    def last_saved_at(self):
        r"""Gets the last_saved_at of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存时间。 **取值范围：** ISO 8601日期时间格式字符串。

        :return: The last_saved_at of this CreateCoreBrowserProfileResponse.
        :rtype: datetime
        """
        return self._last_saved_at

    @last_saved_at.setter
    def last_saved_at(self, last_saved_at):
        r"""Sets the last_saved_at of this CreateCoreBrowserProfileResponse.

        **参数解释：** 最近保存时间。 **取值范围：** ISO 8601日期时间格式字符串。

        :param last_saved_at: The last_saved_at of this CreateCoreBrowserProfileResponse.
        :type last_saved_at: datetime
        """
        self._last_saved_at = last_saved_at

    @property
    def tags(self):
        r"""Gets the tags of this CreateCoreBrowserProfileResponse.

        **参数解释：** 资源标签。 **取值范围：** 数组长度0到20个元素。

        :return: The tags of this CreateCoreBrowserProfileResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreToolsTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateCoreBrowserProfileResponse.

        **参数解释：** 资源标签。 **取值范围：** 数组长度0到20个元素。

        :param tags: The tags of this CreateCoreBrowserProfileResponse.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreToolsTag`]
        """
        self._tags = tags

    @property
    def created_at(self):
        r"""Gets the created_at of this CreateCoreBrowserProfileResponse.

        **参数解释：** 创建时间。 **取值范围：** ISO 8601日期时间格式字符串。

        :return: The created_at of this CreateCoreBrowserProfileResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this CreateCoreBrowserProfileResponse.

        **参数解释：** 创建时间。 **取值范围：** ISO 8601日期时间格式字符串。

        :param created_at: The created_at of this CreateCoreBrowserProfileResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    def to_dict(self):
        import warnings
        warnings.warn("CreateCoreBrowserProfileResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, CreateCoreBrowserProfileResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

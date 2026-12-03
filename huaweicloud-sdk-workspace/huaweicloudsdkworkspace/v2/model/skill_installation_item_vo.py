# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SkillInstallationItemVO:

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
        'instance_id': 'str',
        'instance_name': 'str',
        'skill_id': 'str',
        'display_name': 'str',
        'slug': 'str',
        'package_id': 'str',
        'version': 'str',
        'install_status': 'InstallStatusEnum',
        'installed_at': 'str',
        'last_error': 'str',
        'enabled': 'bool'
    }

    attribute_map = {
        'id': 'id',
        'instance_id': 'instance_id',
        'instance_name': 'instance_name',
        'skill_id': 'skill_id',
        'display_name': 'display_name',
        'slug': 'slug',
        'package_id': 'package_id',
        'version': 'version',
        'install_status': 'install_status',
        'installed_at': 'installed_at',
        'last_error': 'last_error',
        'enabled': 'enabled'
    }

    def __init__(self, id=None, instance_id=None, instance_name=None, skill_id=None, display_name=None, slug=None, package_id=None, version=None, install_status=None, installed_at=None, last_error=None, enabled=None):
        r"""SkillInstallationItemVO

        The model defined in huaweicloud sdk

        :param id: 安装记录ID。
        :type id: str
        :param instance_id: 实例ID。
        :type instance_id: str
        :param instance_name: 实例名称。
        :type instance_name: str
        :param skill_id: 技能ID。
        :type skill_id: str
        :param display_name: 技能名称。
        :type display_name: str
        :param slug: 技能slug。
        :type slug: str
        :param package_id: 已安装的技能包ID。
        :type package_id: str
        :param version: 已安装的技能包版本号。
        :type version: str
        :param install_status: 
        :type install_status: :class:`huaweicloudsdkworkspace.v2.InstallStatusEnum`
        :param installed_at: 安装时间（ISO8601格式，UTC时区）。
        :type installed_at: str
        :param last_error: 最近一次错误信息。
        :type last_error: str
        :param enabled: 是否启用。当前版本固定返回 null，启用/禁用能力由独立特性提供。
        :type enabled: bool
        """
        
        

        self._id = None
        self._instance_id = None
        self._instance_name = None
        self._skill_id = None
        self._display_name = None
        self._slug = None
        self._package_id = None
        self._version = None
        self._install_status = None
        self._installed_at = None
        self._last_error = None
        self._enabled = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if instance_id is not None:
            self.instance_id = instance_id
        if instance_name is not None:
            self.instance_name = instance_name
        if skill_id is not None:
            self.skill_id = skill_id
        if display_name is not None:
            self.display_name = display_name
        if slug is not None:
            self.slug = slug
        if package_id is not None:
            self.package_id = package_id
        if version is not None:
            self.version = version
        if install_status is not None:
            self.install_status = install_status
        if installed_at is not None:
            self.installed_at = installed_at
        if last_error is not None:
            self.last_error = last_error
        if enabled is not None:
            self.enabled = enabled

    @property
    def id(self):
        r"""Gets the id of this SkillInstallationItemVO.

        安装记录ID。

        :return: The id of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this SkillInstallationItemVO.

        安装记录ID。

        :param id: The id of this SkillInstallationItemVO.
        :type id: str
        """
        self._id = id

    @property
    def instance_id(self):
        r"""Gets the instance_id of this SkillInstallationItemVO.

        实例ID。

        :return: The instance_id of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._instance_id

    @instance_id.setter
    def instance_id(self, instance_id):
        r"""Sets the instance_id of this SkillInstallationItemVO.

        实例ID。

        :param instance_id: The instance_id of this SkillInstallationItemVO.
        :type instance_id: str
        """
        self._instance_id = instance_id

    @property
    def instance_name(self):
        r"""Gets the instance_name of this SkillInstallationItemVO.

        实例名称。

        :return: The instance_name of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this SkillInstallationItemVO.

        实例名称。

        :param instance_name: The instance_name of this SkillInstallationItemVO.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def skill_id(self):
        r"""Gets the skill_id of this SkillInstallationItemVO.

        技能ID。

        :return: The skill_id of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._skill_id

    @skill_id.setter
    def skill_id(self, skill_id):
        r"""Sets the skill_id of this SkillInstallationItemVO.

        技能ID。

        :param skill_id: The skill_id of this SkillInstallationItemVO.
        :type skill_id: str
        """
        self._skill_id = skill_id

    @property
    def display_name(self):
        r"""Gets the display_name of this SkillInstallationItemVO.

        技能名称。

        :return: The display_name of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._display_name

    @display_name.setter
    def display_name(self, display_name):
        r"""Sets the display_name of this SkillInstallationItemVO.

        技能名称。

        :param display_name: The display_name of this SkillInstallationItemVO.
        :type display_name: str
        """
        self._display_name = display_name

    @property
    def slug(self):
        r"""Gets the slug of this SkillInstallationItemVO.

        技能slug。

        :return: The slug of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._slug

    @slug.setter
    def slug(self, slug):
        r"""Sets the slug of this SkillInstallationItemVO.

        技能slug。

        :param slug: The slug of this SkillInstallationItemVO.
        :type slug: str
        """
        self._slug = slug

    @property
    def package_id(self):
        r"""Gets the package_id of this SkillInstallationItemVO.

        已安装的技能包ID。

        :return: The package_id of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._package_id

    @package_id.setter
    def package_id(self, package_id):
        r"""Sets the package_id of this SkillInstallationItemVO.

        已安装的技能包ID。

        :param package_id: The package_id of this SkillInstallationItemVO.
        :type package_id: str
        """
        self._package_id = package_id

    @property
    def version(self):
        r"""Gets the version of this SkillInstallationItemVO.

        已安装的技能包版本号。

        :return: The version of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this SkillInstallationItemVO.

        已安装的技能包版本号。

        :param version: The version of this SkillInstallationItemVO.
        :type version: str
        """
        self._version = version

    @property
    def install_status(self):
        r"""Gets the install_status of this SkillInstallationItemVO.

        :return: The install_status of this SkillInstallationItemVO.
        :rtype: :class:`huaweicloudsdkworkspace.v2.InstallStatusEnum`
        """
        return self._install_status

    @install_status.setter
    def install_status(self, install_status):
        r"""Sets the install_status of this SkillInstallationItemVO.

        :param install_status: The install_status of this SkillInstallationItemVO.
        :type install_status: :class:`huaweicloudsdkworkspace.v2.InstallStatusEnum`
        """
        self._install_status = install_status

    @property
    def installed_at(self):
        r"""Gets the installed_at of this SkillInstallationItemVO.

        安装时间（ISO8601格式，UTC时区）。

        :return: The installed_at of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._installed_at

    @installed_at.setter
    def installed_at(self, installed_at):
        r"""Sets the installed_at of this SkillInstallationItemVO.

        安装时间（ISO8601格式，UTC时区）。

        :param installed_at: The installed_at of this SkillInstallationItemVO.
        :type installed_at: str
        """
        self._installed_at = installed_at

    @property
    def last_error(self):
        r"""Gets the last_error of this SkillInstallationItemVO.

        最近一次错误信息。

        :return: The last_error of this SkillInstallationItemVO.
        :rtype: str
        """
        return self._last_error

    @last_error.setter
    def last_error(self, last_error):
        r"""Sets the last_error of this SkillInstallationItemVO.

        最近一次错误信息。

        :param last_error: The last_error of this SkillInstallationItemVO.
        :type last_error: str
        """
        self._last_error = last_error

    @property
    def enabled(self):
        r"""Gets the enabled of this SkillInstallationItemVO.

        是否启用。当前版本固定返回 null，启用/禁用能力由独立特性提供。

        :return: The enabled of this SkillInstallationItemVO.
        :rtype: bool
        """
        return self._enabled

    @enabled.setter
    def enabled(self, enabled):
        r"""Sets the enabled of this SkillInstallationItemVO.

        是否启用。当前版本固定返回 null，启用/禁用能力由独立特性提供。

        :param enabled: The enabled of this SkillInstallationItemVO.
        :type enabled: bool
        """
        self._enabled = enabled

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
        if not isinstance(other, SkillInstallationItemVO):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

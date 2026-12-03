# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SkillInstallationEventItemVO:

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
        'action': 'str',
        'result': 'str',
        'from_package_id': 'str',
        'from_version': 'str',
        'to_package_id': 'str',
        'version': 'str',
        'error_message': 'str',
        'operated_by': 'str',
        'operated_role': 'str',
        'operated_at': 'str',
        'finished_at': 'str'
    }

    attribute_map = {
        'id': 'id',
        'instance_id': 'instance_id',
        'instance_name': 'instance_name',
        'skill_id': 'skill_id',
        'display_name': 'display_name',
        'slug': 'slug',
        'action': 'action',
        'result': 'result',
        'from_package_id': 'from_package_id',
        'from_version': 'from_version',
        'to_package_id': 'to_package_id',
        'version': 'version',
        'error_message': 'error_message',
        'operated_by': 'operated_by',
        'operated_role': 'operated_role',
        'operated_at': 'operated_at',
        'finished_at': 'finished_at'
    }

    def __init__(self, id=None, instance_id=None, instance_name=None, skill_id=None, display_name=None, slug=None, action=None, result=None, from_package_id=None, from_version=None, to_package_id=None, version=None, error_message=None, operated_by=None, operated_role=None, operated_at=None, finished_at=None):
        r"""SkillInstallationEventItemVO

        The model defined in huaweicloud sdk

        :param id: 事件ID。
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
        :param action: 操作类型：INSTALL/UNINSTALL/UPGRADE/ROLLBACK。
        :type action: str
        :param result: 操作结果：SUCCESS/FAILED。
        :type result: str
        :param from_package_id: 原技能包ID（升级/回滚时有值）。
        :type from_package_id: str
        :param from_version: 原技能包版本号。
        :type from_version: str
        :param to_package_id: 目标技能包ID。
        :type to_package_id: str
        :param version: 目标技能包版本号。
        :type version: str
        :param error_message: 失败时的错误信息。
        :type error_message: str
        :param operated_by: 操作人。
        :type operated_by: str
        :param operated_role: 操作人角色：COMMON/TENANT。
        :type operated_role: str
        :param operated_at: 操作发起时间（ISO8601格式，UTC时区）。
        :type operated_at: str
        :param finished_at: 操作完成时间（ISO8601格式，UTC时区）。
        :type finished_at: str
        """
        
        

        self._id = None
        self._instance_id = None
        self._instance_name = None
        self._skill_id = None
        self._display_name = None
        self._slug = None
        self._action = None
        self._result = None
        self._from_package_id = None
        self._from_version = None
        self._to_package_id = None
        self._version = None
        self._error_message = None
        self._operated_by = None
        self._operated_role = None
        self._operated_at = None
        self._finished_at = None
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
        if action is not None:
            self.action = action
        if result is not None:
            self.result = result
        if from_package_id is not None:
            self.from_package_id = from_package_id
        if from_version is not None:
            self.from_version = from_version
        if to_package_id is not None:
            self.to_package_id = to_package_id
        if version is not None:
            self.version = version
        if error_message is not None:
            self.error_message = error_message
        if operated_by is not None:
            self.operated_by = operated_by
        if operated_role is not None:
            self.operated_role = operated_role
        if operated_at is not None:
            self.operated_at = operated_at
        if finished_at is not None:
            self.finished_at = finished_at

    @property
    def id(self):
        r"""Gets the id of this SkillInstallationEventItemVO.

        事件ID。

        :return: The id of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this SkillInstallationEventItemVO.

        事件ID。

        :param id: The id of this SkillInstallationEventItemVO.
        :type id: str
        """
        self._id = id

    @property
    def instance_id(self):
        r"""Gets the instance_id of this SkillInstallationEventItemVO.

        实例ID。

        :return: The instance_id of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._instance_id

    @instance_id.setter
    def instance_id(self, instance_id):
        r"""Sets the instance_id of this SkillInstallationEventItemVO.

        实例ID。

        :param instance_id: The instance_id of this SkillInstallationEventItemVO.
        :type instance_id: str
        """
        self._instance_id = instance_id

    @property
    def instance_name(self):
        r"""Gets the instance_name of this SkillInstallationEventItemVO.

        实例名称。

        :return: The instance_name of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this SkillInstallationEventItemVO.

        实例名称。

        :param instance_name: The instance_name of this SkillInstallationEventItemVO.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def skill_id(self):
        r"""Gets the skill_id of this SkillInstallationEventItemVO.

        技能ID。

        :return: The skill_id of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._skill_id

    @skill_id.setter
    def skill_id(self, skill_id):
        r"""Sets the skill_id of this SkillInstallationEventItemVO.

        技能ID。

        :param skill_id: The skill_id of this SkillInstallationEventItemVO.
        :type skill_id: str
        """
        self._skill_id = skill_id

    @property
    def display_name(self):
        r"""Gets the display_name of this SkillInstallationEventItemVO.

        技能名称。

        :return: The display_name of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._display_name

    @display_name.setter
    def display_name(self, display_name):
        r"""Sets the display_name of this SkillInstallationEventItemVO.

        技能名称。

        :param display_name: The display_name of this SkillInstallationEventItemVO.
        :type display_name: str
        """
        self._display_name = display_name

    @property
    def slug(self):
        r"""Gets the slug of this SkillInstallationEventItemVO.

        技能slug。

        :return: The slug of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._slug

    @slug.setter
    def slug(self, slug):
        r"""Sets the slug of this SkillInstallationEventItemVO.

        技能slug。

        :param slug: The slug of this SkillInstallationEventItemVO.
        :type slug: str
        """
        self._slug = slug

    @property
    def action(self):
        r"""Gets the action of this SkillInstallationEventItemVO.

        操作类型：INSTALL/UNINSTALL/UPGRADE/ROLLBACK。

        :return: The action of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._action

    @action.setter
    def action(self, action):
        r"""Sets the action of this SkillInstallationEventItemVO.

        操作类型：INSTALL/UNINSTALL/UPGRADE/ROLLBACK。

        :param action: The action of this SkillInstallationEventItemVO.
        :type action: str
        """
        self._action = action

    @property
    def result(self):
        r"""Gets the result of this SkillInstallationEventItemVO.

        操作结果：SUCCESS/FAILED。

        :return: The result of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._result

    @result.setter
    def result(self, result):
        r"""Sets the result of this SkillInstallationEventItemVO.

        操作结果：SUCCESS/FAILED。

        :param result: The result of this SkillInstallationEventItemVO.
        :type result: str
        """
        self._result = result

    @property
    def from_package_id(self):
        r"""Gets the from_package_id of this SkillInstallationEventItemVO.

        原技能包ID（升级/回滚时有值）。

        :return: The from_package_id of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._from_package_id

    @from_package_id.setter
    def from_package_id(self, from_package_id):
        r"""Sets the from_package_id of this SkillInstallationEventItemVO.

        原技能包ID（升级/回滚时有值）。

        :param from_package_id: The from_package_id of this SkillInstallationEventItemVO.
        :type from_package_id: str
        """
        self._from_package_id = from_package_id

    @property
    def from_version(self):
        r"""Gets the from_version of this SkillInstallationEventItemVO.

        原技能包版本号。

        :return: The from_version of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._from_version

    @from_version.setter
    def from_version(self, from_version):
        r"""Sets the from_version of this SkillInstallationEventItemVO.

        原技能包版本号。

        :param from_version: The from_version of this SkillInstallationEventItemVO.
        :type from_version: str
        """
        self._from_version = from_version

    @property
    def to_package_id(self):
        r"""Gets the to_package_id of this SkillInstallationEventItemVO.

        目标技能包ID。

        :return: The to_package_id of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._to_package_id

    @to_package_id.setter
    def to_package_id(self, to_package_id):
        r"""Sets the to_package_id of this SkillInstallationEventItemVO.

        目标技能包ID。

        :param to_package_id: The to_package_id of this SkillInstallationEventItemVO.
        :type to_package_id: str
        """
        self._to_package_id = to_package_id

    @property
    def version(self):
        r"""Gets the version of this SkillInstallationEventItemVO.

        目标技能包版本号。

        :return: The version of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this SkillInstallationEventItemVO.

        目标技能包版本号。

        :param version: The version of this SkillInstallationEventItemVO.
        :type version: str
        """
        self._version = version

    @property
    def error_message(self):
        r"""Gets the error_message of this SkillInstallationEventItemVO.

        失败时的错误信息。

        :return: The error_message of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._error_message

    @error_message.setter
    def error_message(self, error_message):
        r"""Sets the error_message of this SkillInstallationEventItemVO.

        失败时的错误信息。

        :param error_message: The error_message of this SkillInstallationEventItemVO.
        :type error_message: str
        """
        self._error_message = error_message

    @property
    def operated_by(self):
        r"""Gets the operated_by of this SkillInstallationEventItemVO.

        操作人。

        :return: The operated_by of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._operated_by

    @operated_by.setter
    def operated_by(self, operated_by):
        r"""Sets the operated_by of this SkillInstallationEventItemVO.

        操作人。

        :param operated_by: The operated_by of this SkillInstallationEventItemVO.
        :type operated_by: str
        """
        self._operated_by = operated_by

    @property
    def operated_role(self):
        r"""Gets the operated_role of this SkillInstallationEventItemVO.

        操作人角色：COMMON/TENANT。

        :return: The operated_role of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._operated_role

    @operated_role.setter
    def operated_role(self, operated_role):
        r"""Sets the operated_role of this SkillInstallationEventItemVO.

        操作人角色：COMMON/TENANT。

        :param operated_role: The operated_role of this SkillInstallationEventItemVO.
        :type operated_role: str
        """
        self._operated_role = operated_role

    @property
    def operated_at(self):
        r"""Gets the operated_at of this SkillInstallationEventItemVO.

        操作发起时间（ISO8601格式，UTC时区）。

        :return: The operated_at of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._operated_at

    @operated_at.setter
    def operated_at(self, operated_at):
        r"""Sets the operated_at of this SkillInstallationEventItemVO.

        操作发起时间（ISO8601格式，UTC时区）。

        :param operated_at: The operated_at of this SkillInstallationEventItemVO.
        :type operated_at: str
        """
        self._operated_at = operated_at

    @property
    def finished_at(self):
        r"""Gets the finished_at of this SkillInstallationEventItemVO.

        操作完成时间（ISO8601格式，UTC时区）。

        :return: The finished_at of this SkillInstallationEventItemVO.
        :rtype: str
        """
        return self._finished_at

    @finished_at.setter
    def finished_at(self, finished_at):
        r"""Sets the finished_at of this SkillInstallationEventItemVO.

        操作完成时间（ISO8601格式，UTC时区）。

        :param finished_at: The finished_at of this SkillInstallationEventItemVO.
        :type finished_at: str
        """
        self._finished_at = finished_at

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
        if not isinstance(other, SkillInstallationEventItemVO):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

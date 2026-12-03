# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CheckKerberosPasswordRsp:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'user_name': 'str',
        'pwd_last_set_time': 'str',
        'pwd_never_expired': 'bool',
        'pwd_valid_days': 'int',
        'pwd_valid': 'bool',
        'account_never_expired': 'bool',
        'account_expired_time': 'str'
    }

    attribute_map = {
        'user_name': 'user_name',
        'pwd_last_set_time': 'pwd_last_set_time',
        'pwd_never_expired': 'pwd_never_expired',
        'pwd_valid_days': 'pwd_valid_days',
        'pwd_valid': 'pwd_valid',
        'account_never_expired': 'account_never_expired',
        'account_expired_time': 'account_expired_time'
    }

    def __init__(self, user_name=None, pwd_last_set_time=None, pwd_never_expired=None, pwd_valid_days=None, pwd_valid=None, account_never_expired=None, account_expired_time=None):
        r"""CheckKerberosPasswordRsp

        The model defined in huaweicloud sdk

        :param user_name: AD ldap连接账号。
        :type user_name: str
        :param pwd_last_set_time: 上次修改密码时间。
        :type pwd_last_set_time: str
        :param pwd_never_expired: 密码永不过期。
        :type pwd_never_expired: bool
        :param pwd_valid_days: 密码有效天数。
        :type pwd_valid_days: int
        :param pwd_valid: 密码正确性。
        :type pwd_valid: bool
        :param account_never_expired: 账户永不过期。
        :type account_never_expired: bool
        :param account_expired_time: 账户过期时间。
        :type account_expired_time: str
        """
        
        

        self._user_name = None
        self._pwd_last_set_time = None
        self._pwd_never_expired = None
        self._pwd_valid_days = None
        self._pwd_valid = None
        self._account_never_expired = None
        self._account_expired_time = None
        self.discriminator = None

        if user_name is not None:
            self.user_name = user_name
        if pwd_last_set_time is not None:
            self.pwd_last_set_time = pwd_last_set_time
        if pwd_never_expired is not None:
            self.pwd_never_expired = pwd_never_expired
        if pwd_valid_days is not None:
            self.pwd_valid_days = pwd_valid_days
        if pwd_valid is not None:
            self.pwd_valid = pwd_valid
        if account_never_expired is not None:
            self.account_never_expired = account_never_expired
        if account_expired_time is not None:
            self.account_expired_time = account_expired_time

    @property
    def user_name(self):
        r"""Gets the user_name of this CheckKerberosPasswordRsp.

        AD ldap连接账号。

        :return: The user_name of this CheckKerberosPasswordRsp.
        :rtype: str
        """
        return self._user_name

    @user_name.setter
    def user_name(self, user_name):
        r"""Sets the user_name of this CheckKerberosPasswordRsp.

        AD ldap连接账号。

        :param user_name: The user_name of this CheckKerberosPasswordRsp.
        :type user_name: str
        """
        self._user_name = user_name

    @property
    def pwd_last_set_time(self):
        r"""Gets the pwd_last_set_time of this CheckKerberosPasswordRsp.

        上次修改密码时间。

        :return: The pwd_last_set_time of this CheckKerberosPasswordRsp.
        :rtype: str
        """
        return self._pwd_last_set_time

    @pwd_last_set_time.setter
    def pwd_last_set_time(self, pwd_last_set_time):
        r"""Sets the pwd_last_set_time of this CheckKerberosPasswordRsp.

        上次修改密码时间。

        :param pwd_last_set_time: The pwd_last_set_time of this CheckKerberosPasswordRsp.
        :type pwd_last_set_time: str
        """
        self._pwd_last_set_time = pwd_last_set_time

    @property
    def pwd_never_expired(self):
        r"""Gets the pwd_never_expired of this CheckKerberosPasswordRsp.

        密码永不过期。

        :return: The pwd_never_expired of this CheckKerberosPasswordRsp.
        :rtype: bool
        """
        return self._pwd_never_expired

    @pwd_never_expired.setter
    def pwd_never_expired(self, pwd_never_expired):
        r"""Sets the pwd_never_expired of this CheckKerberosPasswordRsp.

        密码永不过期。

        :param pwd_never_expired: The pwd_never_expired of this CheckKerberosPasswordRsp.
        :type pwd_never_expired: bool
        """
        self._pwd_never_expired = pwd_never_expired

    @property
    def pwd_valid_days(self):
        r"""Gets the pwd_valid_days of this CheckKerberosPasswordRsp.

        密码有效天数。

        :return: The pwd_valid_days of this CheckKerberosPasswordRsp.
        :rtype: int
        """
        return self._pwd_valid_days

    @pwd_valid_days.setter
    def pwd_valid_days(self, pwd_valid_days):
        r"""Sets the pwd_valid_days of this CheckKerberosPasswordRsp.

        密码有效天数。

        :param pwd_valid_days: The pwd_valid_days of this CheckKerberosPasswordRsp.
        :type pwd_valid_days: int
        """
        self._pwd_valid_days = pwd_valid_days

    @property
    def pwd_valid(self):
        r"""Gets the pwd_valid of this CheckKerberosPasswordRsp.

        密码正确性。

        :return: The pwd_valid of this CheckKerberosPasswordRsp.
        :rtype: bool
        """
        return self._pwd_valid

    @pwd_valid.setter
    def pwd_valid(self, pwd_valid):
        r"""Sets the pwd_valid of this CheckKerberosPasswordRsp.

        密码正确性。

        :param pwd_valid: The pwd_valid of this CheckKerberosPasswordRsp.
        :type pwd_valid: bool
        """
        self._pwd_valid = pwd_valid

    @property
    def account_never_expired(self):
        r"""Gets the account_never_expired of this CheckKerberosPasswordRsp.

        账户永不过期。

        :return: The account_never_expired of this CheckKerberosPasswordRsp.
        :rtype: bool
        """
        return self._account_never_expired

    @account_never_expired.setter
    def account_never_expired(self, account_never_expired):
        r"""Sets the account_never_expired of this CheckKerberosPasswordRsp.

        账户永不过期。

        :param account_never_expired: The account_never_expired of this CheckKerberosPasswordRsp.
        :type account_never_expired: bool
        """
        self._account_never_expired = account_never_expired

    @property
    def account_expired_time(self):
        r"""Gets the account_expired_time of this CheckKerberosPasswordRsp.

        账户过期时间。

        :return: The account_expired_time of this CheckKerberosPasswordRsp.
        :rtype: str
        """
        return self._account_expired_time

    @account_expired_time.setter
    def account_expired_time(self, account_expired_time):
        r"""Sets the account_expired_time of this CheckKerberosPasswordRsp.

        账户过期时间。

        :param account_expired_time: The account_expired_time of this CheckKerberosPasswordRsp.
        :type account_expired_time: str
        """
        self._account_expired_time = account_expired_time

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
        if not isinstance(other, CheckKerberosPasswordRsp):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
